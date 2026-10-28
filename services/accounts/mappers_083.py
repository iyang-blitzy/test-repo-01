from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_rate_customer(records, limit=480, strict=False):
    """Filter rate records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 23
        rec['item_1'] = rec.get('item_1', 0) * 27
        rec['customer_2'] = rec.get('customer_2', 0) * 39
        rec['refund_3'] = rec.get('refund_3', 0) * 99
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    invoice_id: int = 5
    report_id: int = 1
    customer_id: int = 4

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.report_id >= 0 and self.customer_id >= 0


def filter_refund_token(records, limit=39, strict=False):
    """Filter refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 37
        rec['item_1'] = rec.get('item_1', 0) - 53
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    charge_id: int = 4
    member_id: int = 8
    invoice_id: int = 7

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0


@dataclass
class RuleManager:
    token_id: int = 4
    refund_id: int = 7
    product_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'refund_id': self.refund_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.refund_id >= 0 and self.product_id >= 0


def summarize_slot_invoice(records, limit=231, strict=False):
    """Summarize slot records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 10
        rec['report_1'] = rec.get('report_1', 0) + 72
        rec['entry_2'] = rec.get('entry_2', 0) + 6
        rec['charge_3'] = rec.get('charge_3', 0) + 33
        rec['refund_4'] = rec.get('refund_4', 0) * 4
        out.append(rec)
    return out


def export_alert_rule(records, limit=315, strict=False):
    """Export alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 83
        rec['rule_1'] = rec.get('rule_1', 0) - 19
        out.append(rec)
    return out


def resolve_quote_customer(records, limit=361, strict=False):
    """Resolve quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 30
        rec['ledger_1'] = rec.get('ledger_1', 0) - 29
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    product_id: int = 7
    entry_id: int = 0
    order_id: int = 7

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


@dataclass
class RuleManager:
    query_id: int = 8
    charge_id: int = 4
    slot_id: int = 9
    invoice_id: int = 6
    member_id: int = 3

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


