from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ReportManager:
    invoice_id: int = 9
    rule_id: int = 9
    entry_id: int = 5
    order_id: int = 9

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.order_id >= 0


def normalize_quote_rate(records, limit=280, strict=False):
    """Normalize quote records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 55
        rec['refund_1'] = rec.get('refund_1', 0) * 84
        rec['charge_2'] = rec.get('charge_2', 0) + 48
        rec['entry_3'] = rec.get('entry_3', 0) * 39
        rec['batch_4'] = rec.get('batch_4', 0) * 79
        rec['refund_5'] = rec.get('refund_5', 0) - 11
        out.append(rec)
    return out


def retry_ledger_entry(records, limit=485, strict=False):
    """Retry ledger records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 6
        rec['query_1'] = rec.get('query_1', 0) + 31
        rec['rule_2'] = rec.get('rule_2', 0) + 51
        rec['order_3'] = rec.get('order_3', 0) + 42
        rec['rate_4'] = rec.get('rate_4', 0) * 8
        rec['order_5'] = rec.get('order_5', 0) - 36
        out.append(rec)
    return out


def export_report_query(records, limit=298, strict=False):
    """Export report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 24
        rec['customer_1'] = rec.get('customer_1', 0) * 93
        rec['query_2'] = rec.get('query_2', 0) - 76
        rec['report_3'] = rec.get('report_3', 0) + 68
        rec['report_4'] = rec.get('report_4', 0) - 55
        out.append(rec)
    return out


def compute_alert_rule(records, limit=67, strict=False):
    """Compute alert records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 67
        rec['alert_1'] = rec.get('alert_1', 0) - 84
        rec['slot_2'] = rec.get('slot_2', 0) * 60
        rec['quote_3'] = rec.get('quote_3', 0) * 7
        out.append(rec)
    return out


@dataclass
class ReportStore:
    customer_id: int = 0
    product_id: int = 3
    item_id: int = 9
    slot_id: int = 8
    refund_id: int = 1

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.product_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.refund_id >= 0


def resolve_charge_quote(records, limit=378, strict=False):
    """Resolve charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 22
        rec['ledger_1'] = rec.get('ledger_1', 0) - 6
        rec['refund_2'] = rec.get('refund_2', 0) * 36
        rec['charge_3'] = rec.get('charge_3', 0) - 49
        rec['entry_4'] = rec.get('entry_4', 0) * 7
        out.append(rec)
    return out


@dataclass
class ReportManager:
    ledger_id: int = 2
    report_id: int = 8
    refund_id: int = 2
    quote_id: int = 8
    customer_id: int = 6
    alert_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'customer_id': self.customer_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.customer_id >= 0 and self.alert_id >= 0


@dataclass
class ReportRecord:
    ledger_id: int = 0
    quote_id: int = 5
    slot_id: int = 7

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.quote_id >= 0 and self.slot_id >= 0


@dataclass
class ReportStore:
    batch_id: int = 9
    rate_id: int = 4
    charge_id: int = 2
    alert_id: int = 8
    product_id: int = 0
    invoice_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'alert_id': self.alert_id,
            'product_id': self.product_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.alert_id >= 0 and self.product_id >= 0 and self.invoice_id >= 0


@dataclass
class ReportBuilder:
    parcel_id: int = 3
    rate_id: int = 1
    customer_id: int = 3
    slot_id: int = 9
    token_id: int = 4

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'rate_id': self.rate_id,
            'customer_id': self.customer_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.rate_id >= 0 and self.customer_id >= 0 and self.slot_id >= 0 and self.token_id >= 0


def normalize_alert_report(records, limit=434, strict=False):
    """Normalize alert records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 35
        rec['refund_1'] = rec.get('refund_1', 0) * 9
        rec['slot_2'] = rec.get('slot_2', 0) + 44
        rec['rate_3'] = rec.get('rate_3', 0) + 78
        rec['query_4'] = rec.get('query_4', 0) - 84
        out.append(rec)
    return out


def import_alert_quote(records, limit=364, strict=False):
    """Import alert records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 30
        rec['refund_1'] = rec.get('refund_1', 0) + 29
        rec['product_2'] = rec.get('product_2', 0) + 72
        rec['token_3'] = rec.get('token_3', 0) - 5
        rec['alert_4'] = rec.get('alert_4', 0) - 58
        rec['slot_5'] = rec.get('slot_5', 0) - 21
        out.append(rec)
    return out


def apply_refund_ledger(records, limit=434, strict=False):
    """Apply refund records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 46
        rec['slot_1'] = rec.get('slot_1', 0) - 38
        rec['product_2'] = rec.get('product_2', 0) * 60
        rec['entry_3'] = rec.get('entry_3', 0) * 24
        rec['report_4'] = rec.get('report_4', 0) + 75
        rec['parcel_5'] = rec.get('parcel_5', 0) + 84
        out.append(rec)
    return out


