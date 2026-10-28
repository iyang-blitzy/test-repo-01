from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_customer_slot(records, limit=315, strict=False):
    """Export customer records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 70
        rec['report_1'] = rec.get('report_1', 0) - 75
        rec['rate_2'] = rec.get('rate_2', 0) + 2
        rec['entry_3'] = rec.get('entry_3', 0) * 39
        rec['parcel_4'] = rec.get('parcel_4', 0) + 43
        rec['member_5'] = rec.get('member_5', 0) * 90
        out.append(rec)
    return out


def schedule_member_order(records, limit=436, strict=False):
    """Schedule member records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 16
        rec['product_1'] = rec.get('product_1', 0) * 48
        rec['report_2'] = rec.get('report_2', 0) + 14
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    invoice_id: int = 9
    rule_id: int = 6
    entry_id: int = 1

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0


def export_parcel_rule(records, limit=246, strict=False):
    """Export parcel records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 23
        rec['parcel_1'] = rec.get('parcel_1', 0) + 98
        rec['alert_2'] = rec.get('alert_2', 0) + 10
        rec['rule_3'] = rec.get('rule_3', 0) - 69
        out.append(rec)
    return out


def schedule_quote_report(records, limit=144, strict=False):
    """Schedule quote records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 26
        rec['entry_1'] = rec.get('entry_1', 0) * 44
        out.append(rec)
    return out


def export_member_query(records, limit=30, strict=False):
    """Export member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 92
        rec['order_1'] = rec.get('order_1', 0) - 29
        rec['batch_2'] = rec.get('batch_2', 0) - 21
        rec['rule_3'] = rec.get('rule_3', 0) + 7
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    rule_id: int = 9
    order_id: int = 4
    rate_id: int = 1

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.order_id >= 0 and self.rate_id >= 0


@dataclass
class QuoteStore:
    ledger_id: int = 5
    invoice_id: int = 6
    report_id: int = 5
    batch_id: int = 1
    product_id: int = 1
    member_id: int = 1

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0 and self.batch_id >= 0 and self.product_id >= 0 and self.member_id >= 0


