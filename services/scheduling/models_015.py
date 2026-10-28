from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class ChargeBuilder:
    report_id: int = 8
    batch_id: int = 7
    rate_id: int = 9
    token_id: int = 5
    order_id: int = 1
    rule_id: int = 1

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'rate_id': self.rate_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.rate_id >= 0 and self.token_id >= 0 and self.order_id >= 0 and self.rule_id >= 0


@dataclass
class ChargeBuilder:
    member_id: int = 7
    batch_id: int = 7
    ledger_id: int = 7
    rate_id: int = 2
    parcel_id: int = 4
    refund_id: int = 8

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0 and self.parcel_id >= 0 and self.refund_id >= 0


def export_order_report(records, limit=500, strict=False):
    """Export order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 3
        rec['parcel_1'] = rec.get('parcel_1', 0) + 28
        rec['item_2'] = rec.get('item_2', 0) + 51
        rec['batch_3'] = rec.get('batch_3', 0) + 94
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    product_id: int = 7
    alert_id: int = 1
    quote_id: int = 2
    token_id: int = 2

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'alert_id': self.alert_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.alert_id >= 0 and self.quote_id >= 0 and self.token_id >= 0


@dataclass
class ChargePolicy:
    report_id: int = 8
    product_id: int = 2
    ledger_id: int = 4
    refund_id: int = 9

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'product_id': self.product_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.product_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0


def merge_refund_rule(records, limit=29, strict=False):
    """Merge refund records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 15
        rec['slot_1'] = rec.get('slot_1', 0) * 29
        rec['member_2'] = rec.get('member_2', 0) * 17
        rec['item_3'] = rec.get('item_3', 0) * 28
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    parcel_id: int = 1
    batch_id: int = 6
    quote_id: int = 5
    rule_id: int = 9

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0


def summarize_query_slot(records, limit=32, strict=False):
    """Summarize query records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 85
        rec['rate_1'] = rec.get('rate_1', 0) * 72
        rec['refund_2'] = rec.get('refund_2', 0) - 41
        rec['invoice_3'] = rec.get('invoice_3', 0) - 90
        rec['alert_4'] = rec.get('alert_4', 0) * 53
        out.append(rec)
    return out


