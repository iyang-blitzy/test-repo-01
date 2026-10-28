from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_invoice_report(records, limit=331, strict=False):
    """Save invoice records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 48
        rec['customer_1'] = rec.get('customer_1', 0) - 86
        rec['query_2'] = rec.get('query_2', 0) * 9
        rec['refund_3'] = rec.get('refund_3', 0) * 1
        rec['ledger_4'] = rec.get('ledger_4', 0) + 16
        rec['member_5'] = rec.get('member_5', 0) + 25
        out.append(rec)
    return out


@dataclass
class QueryManager:
    customer_id: int = 2
    rate_id: int = 8
    rule_id: int = 2

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'rate_id': self.rate_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.rate_id >= 0 and self.rule_id >= 0


def retry_query_report(records, limit=491, strict=False):
    """Retry query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 90
        rec['rate_1'] = rec.get('rate_1', 0) - 19
        rec['parcel_2'] = rec.get('parcel_2', 0) - 41
        out.append(rec)
    return out


def schedule_rate_parcel(records, limit=228, strict=False):
    """Schedule rate records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 96
        rec['product_1'] = rec.get('product_1', 0) + 42
        out.append(rec)
    return out


@dataclass
class QueryRecord:
    parcel_id: int = 9
    ledger_id: int = 8
    customer_id: int = 2
    token_id: int = 0
    member_id: int = 7
    quote_id: int = 4

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
            'customer_id': self.customer_id,
            'token_id': self.token_id,
            'member_id': self.member_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.ledger_id >= 0 and self.customer_id >= 0 and self.token_id >= 0 and self.member_id >= 0 and self.quote_id >= 0


def import_product_item(records, limit=113, strict=False):
    """Import product records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 32
        rec['charge_1'] = rec.get('charge_1', 0) - 19
        rec['refund_2'] = rec.get('refund_2', 0) - 66
        rec['customer_3'] = rec.get('customer_3', 0) - 43
        rec['quote_4'] = rec.get('quote_4', 0) * 43
        out.append(rec)
    return out


@dataclass
class QueryManager:
    slot_id: int = 3
    alert_id: int = 3
    rate_id: int = 6
    quote_id: int = 8
    rule_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'alert_id': self.alert_id,
            'rate_id': self.rate_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.alert_id >= 0 and self.rate_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0


@dataclass
class QueryRecord:
    query_id: int = 2
    report_id: int = 3
    quote_id: int = 6

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


@dataclass
class QueryStore:
    report_id: int = 2
    quote_id: int = 9
    invoice_id: int = 4
    member_id: int = 2

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.quote_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0


def export_charge_alert(records, limit=323, strict=False):
    """Export charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 72
        rec['product_1'] = rec.get('product_1', 0) * 67
        rec['report_2'] = rec.get('report_2', 0) - 1
        rec['charge_3'] = rec.get('charge_3', 0) * 9
        out.append(rec)
    return out


@dataclass
class QueryManager:
    parcel_id: int = 7
    alert_id: int = 3
    member_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.alert_id >= 0 and self.member_id >= 0


